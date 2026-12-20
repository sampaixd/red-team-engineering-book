package main

import (
	"fmt"
	"io/ioutil"
	"log"
)

func main() {
	fileName := "write_data.txt"

	content := []byte("new data")

	err := ioutil.WriteFile(fileName, content, 0644)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("write successful!")
}