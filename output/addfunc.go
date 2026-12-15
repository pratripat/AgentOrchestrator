package main

import "fmt"

// Add adds two integers and returns the result
func Add(a int, b int) int {
	return a + b
}

func main() {
	fmt.Println(Add(5, 3))
}