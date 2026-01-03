import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify, render_template
from number_theory import(
    get_gcd,
    get_lcm,
    is_prime,
    get_prime_factors,
    modular_exponentiation,
    modular_inverse,
    sieve_of_eratosthenes
)
app=Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data=request.json
    op=data.get("operation")
    try:
        if op=="gcd":
            return jsonify(result=get_gcd(int(data["a"]), int(data["b"])))
        if op=="lcm":
            return jsonify(result=get_lcm(int(data["a"]), int(data["b"])))
        if op=="is_prime":
            return jsonify(result=is_prime(int(data["n"])))
        if op=="factors":
            return jsonify(result=get_prime_factors(int(data["n"])))
        if op=="modexp":
            return jsonify(result=modular_exponentiation(int(data["base"]), int(data["exp"]), int(data["mod"])))
        if op== "modinv":
            res=modular_inverse(int(data["a"]), int(data["m"]))
            if res is None:
                return jsonify(error="Inverse doesn't exist")
            return jsonify(result=res)
        if op=="sieve":
            return jsonify(result=sieve_of_eratosthenes(int(data["limit"])))
        return jsonify(error="Invalid operation")
    except Exception as e:
        return jsonify(error=str(e))
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)