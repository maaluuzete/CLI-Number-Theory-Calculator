## Number Theory Calculator
This project implements fundamental algorithms from **Number Theory** with a focus on understanding algorithmic efficiency and mathematical foundations. It started as a **Command-Line Interface (CLI)** calculator and was later extended with a **web-based interface** inspired by the Flavortown aesthetic. 

---

## Features

- Greatest Common Divisor (Euclidean Algorithm);
- Least Common Multiple (using GCD);
- Primality Test (optimized up to √n);
- Prime Factorization;
- Modular Exponentiation (fast exponentiation);
- Modular Inverse (Extended Euclidean Algorithm);
- Prime Generation up to N (Sieve of Eratosthenes);

Available in:
- **CLI mode**
- **Web interface (Flask)**

---

## Example Usage (CLI)
```text
--- Number Theory Calculator ---
1. GCD
2. LCM
3. Modular Exponentiation
4. Modular Inverse
5. Is Prime?
6. Primes up to N (Sieve)
7. Prime Factorization
Q. Quit

Select an option: 4
Number: 3
Modulus: 11
Modular inverse of 3 mod 11 is 4
```
---
## Project Structure
```
number-theory-calculator/
│
├── number_theory.py      # Core number theory algorithms
├── cli/
│   └── main.py               # CLI interface
├── web/
│   └──app.py                # Flask backend for the web interface
│   └──templates/
│       └── index.html        # Web interface HTML
│   └──static/
│       ├── style.css         # Styling 
│       └── script.js         # Frontend logic
├── requirements.txt
├── LICENSE
└── README.md

```
## How to run(CLI)
```
git clone https://github.com/maaluuzete/CLI-Number-Theory-Calculator
cd CLI-Number-Theory-Calculator
python main.py
```
## How to run(Web Interface)
```
git clone https://github.com/maaluuzete/CLI-Number-Theory-Calculator
pip install -r requirements.txt
cd CLI-Number-Theory-Calculator
cd web
python app.py
```
