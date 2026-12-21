package main

import (
	"crypto/aes"
	"crypto/cipher"
	"fmt"
	"io/ioutil"
)

func DecryptFile(inputFile, outputFile string, key []byte) error {
	encryptedData, err := ioutil.ReadFile(inputFile)

	if err != nil {
		return err
	}

	iv := encryptedData[:12]
	ciphertext := encryptedData[12:]

	block, err := aes.NewCipher(key)

	if err != nil {
		return err
	}

	aesgcm, err := cipher.NewGCM(block)

	if err != nil {
		return err
	}

	plaintext, err := aesgcm.Open(nil, iv, ciphertext, nil)

	if err != nil {
		return err
	}

	err = ioutil.WriteFile(outputFile, plaintext, 0644)

	if err != nil {
		return err
	}

	fmt.Printf("Decryption successful! result stored in file %s\n", outputFile)

	return nil
}

func main() {
	inputFile := "write_data.txt.enc"
	outputFile := "write_data.txt.dec"
	key := []byte("01234567890123456789012345678901")

	err := DecryptFile(inputFile, outputFile, key)

	if err != nil {
		fmt.Println("ERROR!", err)
	}
}