package main

import (
	"fmt"
	"os"
	"os/exec"
)

func runCommand(command string, args ...string) (string, error) {
	cmd := exec.Command(command, args...)

	output, err := cmd.CombinedOutput()
	if (err != nil) {
		return "", err
	}
	return string(output), err
}

func main() {
	command := "ls"
	args := []string{"-la"}

	output, err := runCommand(command, args...)

	if (err != nil) {
		fmt.Println("ERROR!", err)
		os.Exit(1)
	}

	fmt.Println("output:", output)


}