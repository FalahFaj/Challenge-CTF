# one pickle

there is a complete divergence between pickle (c implementation, referred to as cpickle) and pickletools because of the `FRAME` opcode.
this bug has remained unpatched for 13 years (tested working since python v3.4.0) (still unpatched btw).

this was discovered (but without explanation) by quasar0147 in the form of partial unicode text occlusion:

```py
>>> Unpickler(BytesIO(PROTO + b'\x05' + FRAME + (7).to_bytes(8,'little') + UNICODE + b'hello world\n' + STOP)).load()
'world'
```

this is already pretty damning since it can be used with `STACK_GLOBAL` to potentially bypass scanners, given there are module names
that align nicely.
i (quasar098) investigated the reason and found this method can be applied further, to almost any opcode, which leads to complete divergence,
including hiding all `find_class` related opcodes from pickletools.

## why this happens

https://peps.python.org/pep-3154/#framing

the FRAME opcode is designed to prevent performance degradation due to many small `read()` calls.
however, it is implemented incorrectly to specification. 

![REAL EYES REALIZE REAL LIES](./image.png)

the first thing to know is that this is realized by a buffering system in the cpickle implementation.

let's assume a BytesIO input. this means the underlying buffer has to do a bunch of reads, assuming there is no FRAME-ing.

in a pickle `PROTO + b'\x05' + FRAME + (7).to_bytes(8,'little') + UNICODE + b'hello world\n' + STOP`,
the `PROTO`, `\x05`, `FRAME`, `b'\x07\x00\x00\x00\x00\x00\x00\x00'`, `UNICODE`, `b'hello world\n'`, and `STOP` are all read in using
`.read()` and `.readline()` one at a time.

https://github.com/python/cpython/blob/v3.14.2/Modules/_pickle.c#L1271C1-L1323C2

```c
static Py_ssize_t
_Unpickler_ReadFromFile(UnpicklerObject *self, Py_ssize_t n)
{
        // ... some code before ...
        PyObject *len;
        /* Prefetch some data without advancing the file pointer, if possible */
        if (self->peek && n < PREFETCH) {  // <-- fails because BytesIO has no .peek()
            len = PyLong_FromSsize_t(PREFETCH);
            if (len == NULL)
                return -1;
            data = _Pickle_FastCall(self->peek, len);
            if (data == NULL) {
                if (!PyErr_ExceptionMatches(PyExc_NotImplementedError))
                    return -1;
                /* peek() is probably not supported by the given file object */
                PyErr_Clear();
                Py_CLEAR(self->peek);
            }
            else {
                read_size = _Unpickler_SetStringInput(self, data);
                Py_DECREF(data);
                if (read_size < 0) {
                    return -1;
                }

                self->prefetched_idx = 0;
                if (n <= read_size)
                    return n;
            }
        }
        len = PyLong_FromSsize_t(n);
        if (len == NULL)
            return -1;
        data = _Pickle_FastCall(self->read, len);  // always run assuming no framing or prefetching
        /// ... more code after ...
}
```

whenever a read happens internally (i.e. to figure out what the next opcode is),
the BytesIO has no `.peek()` attribute, and so the PREFETCH-ing block doesn't happen.
this means the slow path is taken, and `self->read` (the BytesIO `.read()`) is called directly with argument `len`.

the problem is that FRAME reads into the buffer (`self->input_buffer`) an arbitrary number of bytes, which could also
mean in the middle of an opcode argument.

```
PROTO + b'\x05' + FRAME + (7).to_bytes(8,'little') + UNICODE + b'hello world\n' + STOP
```

here are the reads that happen for our prior example, assuming BytesIO (no inherent buffering):
- `PROTO`
- `b'\x05'`
- `FRAME`
- `b'\x07\x00\x00\x00\x00\x00\x00\x00'`

at this point, the `FRAME` opcode has already preloaded 7 bytes after that. these bytes are `Vhello ` (`V` is `UNICODE` opcode byte).
so the unpickler uses `V` as the next opcode since the read call uses the buffer since it's non-empty.
the `UNICODE` opcode handling then tries to read a line (up until `\n`).

https://github.com/python/cpython/blob/v3.14.2/Modules/_pickle.c#L5692

```c
static int
load_unicode(PickleState *state, UnpicklerObject *self)
{
    PyObject *str;
    Py_ssize_t len;
    char *s = NULL;

    if ((len = _Unpickler_Readline(state, self, &s)) < 0)  // <-- lowk a problem
        return -1;
    if (len < 1)
        return bad_readline(state);

    str = PyUnicode_DecodeRawUnicodeEscape(s, len - 1, NULL);
    if (str == NULL)
        return -1;

    PDATA_PUSH(self->stack, str, -1);
    return 0;
}
```

however, the buffer is `hello ` without a newline

https://github.com/python/cpython/blob/v3.14.2/Modules/_pickle.c#L1482-L1509

```c
/* Read a line from the input stream/buffer. If we run off the end of the input
   before hitting \n, raise an error.

   Returns the number of chars read, or -1 on failure. */
static Py_ssize_t
_Unpickler_Readline(PickleState *state, UnpicklerObject *self, char **result)
{
    Py_ssize_t i, num_read;

    for (i = self->next_read_idx; i < self->input_len; i++) {
        if (self->input_buffer[i] == '\n') {
            char *line_start = self->input_buffer + self->next_read_idx;
            num_read = i - self->next_read_idx + 1;
            self->next_read_idx = i + 1;
            return _Unpickler_CopyLine(self, line_start, num_read, result);
        }
    }
    if (!self->read)
        return bad_readline(state);

    /* hmmmmm if we got here i guess there is no '\n' in the buffer ... 
       ... let's completely disregard the old bytes and replace the entire buffer with a readline() call !!!
       this will definitely not cause any issues with pickletools :clueless: !!!! */
    num_read = _Unpickler_ReadFromFile(self, READ_WHOLE_LINE);
    if (num_read < 0)
        return -1;
    if (num_read == 0 || self->input_buffer[num_read - 1] != '\n')
        return bad_readline(state);
    self->next_read_idx = num_read;
    return _Unpickler_CopyLine(self, self->input_buffer, num_read, result);
}
```

those bytes are consumed and a line is read from the BytesIO to replace the current buffer. therefore, only `world\n` is read, discarding `hello `.

a similar strategy can be applied to the "size" argument of `BINBYTES` so on cpickle its a larger size than in pickletools (see solve.py)

so far only this has only been applicable to BytesIO since we do not enter the `self->peek && n < PREFETCH` block in `_Unpickler_ReadFromFile`.

for file objects, data is `PREFETCH`'d in chunks of [8192 * 16](https://github.com/python/cpython/blob/v3.14.2/Modules/_pickle.c#L157).
since the first byte that is read is a singular byte (opcode byte), 8192 * 16 bytes are read in. we must use up that prefetch buffer and
align the FRAME so that the real `.read()` call happens at the same time as the read that discards the BINBYTES argument.

see solve.py for the solution to this challenge. the scanners use file objects so the FRAME information-discarding `.read()` has to be aligned
to fit the `PREFETCH` size.

