package main

import (
	"crypto/aes"
	"crypto/cipher"
	"crypto/rand"
	"fmt"
	"io/ioutil"
)

func GenerateRandomBytes(length int) ([]byte, error) {
	randomBytes := make([]byte, length)
	// _ returns length, which is of no intrest for us
	_, err := rand.Read(randomBytes)

	if err != nil {
		return nil, err
	}
	return randomBytes, nil
}

func EncryptFile(inputFile, outputFile string, key []byte) error {
	plaintext, err := ioutil.ReadFile(inputFile)
	if err != nil {
		return err
	}
	block, err := aes.NewCipher(key)
	if err != nil {
		return err
	}

	iv, err := GenerateRandomBytes(12)
	if err != nil {
		return err
	}

	aesgcm, err := cipher.NewGCM(block)

	ciphertext := aesgcm.Seal(nil, iv, plaintext, nil)

	err = ioutil.WriteFile(outputFile, append(iv, ciphertext...), 0644)

	if err != nil {
		return err
	}

	fmt.Printf("encryption successful, encrypted file with iv 0x%x stored as %s\n", iv, outputFile)
	return nil
}


func main() {
	inputFile := "write_data.txt"
	outputFile := "write_data.txt.enc"

	key := []byte("01234567890123456789012345678901") // 32 bytes, aes256

	err := EncryptFile(inputFile, outputFile, key)

	if err != nil {
		fmt.Println("ERROR!", err)
	}
}