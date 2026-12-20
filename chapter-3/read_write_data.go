package main

import (
	"fmt"
	"io/ioutil"
	"log"
	"os"
)

func main() {
	fileName := "rw_data.txt"
	content := []byte("read write data")

	err := ioutil.WriteFile(fileName, content, 0644)

	if (err != nil) {
		log.Fatal(err)
	}

	fmt.Println("data written successfully!")

	read, err := ioutil.ReadFile(fileName)
	if (err != nil) {
		log.Fatal(err)
	}

	fmt.Println("data read:", string(read))

	err = os.Remove(fileName)

	if (err != nil) {
		log.Fatal(err)
	}

	fmt.Printf("file %s removed successfully!\n", fileName)
}