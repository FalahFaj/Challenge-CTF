docker rm -f unej_siakad
docker build -t unej_siakad .
docker run --name=unej_siakad --rm -p1337:1337 -p8080:8080 -it unej_siakad
