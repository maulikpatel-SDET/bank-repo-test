// Demo Bank: two servers agree on a shared secret. STEP 2: ML-KEM-768 (needs Go 1.24 or later).
package main

import (
	"bytes"
	"crypto/mlkem"
	"fmt"
)

func main() {
	key, _ := mlkem.GenerateKey768()
	s1, ciphertext := key.EncapsulationKey().Encapsulate()
	s2, _ := key.Decapsulate(ciphertext)
	fmt.Println("same secret:", bytes.Equal(s1, s2))
}
