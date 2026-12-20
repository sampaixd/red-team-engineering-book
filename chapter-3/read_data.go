package main

import (
	"fmt"
	"io/ioutil"
	"log"
)

func main() {
	fileName := "data.txt"

	content, err := ioutil.ReadFile(fileName)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(string(content))
	
}