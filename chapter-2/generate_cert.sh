# your own CA
openssl req -x509 -newkey rsa:2048 -nodes -days 365 -keyout ca.key -out ca.crt \
  -subj "/CN=Lab Proxy CA" -addext "basicConstraints=critical,CA:TRUE" \
  -addext "keyUsage=critical,keyCertSign,cRLSign"

# certificate for "localhost", signed by that CA
openssl req -x509 -newkey rsa:2048 -nodes -days 30 -keyout localhost.key -out localhost.crt \
  -CA ca.crt -CAkey ca.key -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost" \
  -addext "basicConstraints=critical,CA:FALSE" -addext "extendedKeyUsage=serverAuth"