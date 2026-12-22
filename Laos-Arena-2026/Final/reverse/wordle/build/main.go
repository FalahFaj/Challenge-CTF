package main

import (
	"fmt"
	"wordle/wordle"
)

func main() {
	err := wordle.ReadConfig()
	if err != nil {
		fmt.Println(err)
		return
	}
	wg, err := wordle.NewGame()
	if err != nil {
		fmt.Println(err)
		return
	}
	err = wg.Play()
	if err != nil {
		fmt.Println(err)
		return
	}
}
