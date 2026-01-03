async function send(operation, data, outputId) {
    const response = await fetch("/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ operation, ...data })
    });

    const result = await response.json();

    document.getElementById(outputId).innerText =
        result.error ? "💔 " + result.error : "💖 Result: " + result.result;
}

function gcd() {
    send("gcd", {
        a: document.getElementById("gcd-a").value,
        b: document.getElementById("gcd-b").value
    }, "gcd-result");
}

function lcm() {
    send("lcm", {
        a: document.getElementById("lcm-a").value,
        b: document.getElementById("lcm-b").value
    }, "lcm-result");
}

function isPrime() {
    send("is_prime", {
        n: document.getElementById("prime-n").value
    }, "prime-result");
}

function factors() {
    send("factors", {
        n: document.getElementById("factor-n").value
    }, "factor-result");
}

function modExp() {
    send("modexp", {
        base: document.getElementById("me-base").value,
        exp: document.getElementById("me-exp").value,
        mod: document.getElementById("me-mod").value
    }, "me-result");
}

function modInv() {
    send("modinv", {
        a: document.getElementById("mi-a").value,
        m: document.getElementById("mi-m").value
    }, "mi-result");
}

function sieve() {
    send("sieve", {
        limit: document.getElementById("sieve-n").value
    }, "sieve-result");
}
