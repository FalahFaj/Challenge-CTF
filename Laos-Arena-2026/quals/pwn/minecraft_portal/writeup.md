# Writeup - Minecraft Portal Dimension

Bug: stack overflow (`read(..., 128)` ke buffer 32). Classic **ret2win**: padding 40 byte (buf 32 + saved rbp 8), `ret` gadget buat alignment, lalu return ke `ignite_portal()`.
