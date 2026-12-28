function calculateTotal(prices) {
    let total = 0;

    for (let i = 0; i < prices.length; i++) {
        total = total + Number(prices[i]);
    }

    return total;
}

let prices = ["10", "20", "30"];

let result = calculateTotal(prices);

console.log("Total:", result);

console.assert(calculateTotal(["10", "20", "30"]) === 60);
console.assert(calculateTotal(["5", "15"]) === 20);
