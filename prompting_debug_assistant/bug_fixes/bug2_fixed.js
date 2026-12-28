function calculateDiscount(price, discount) {
    let finalPrice = price;

    if (discount > 0) {
        finalPrice = price - (price * discount / 100);
    }

    return finalPrice;
}

let price = 100;
let discount = 20;

let result = calculateDiscount(price, discount);

console.log("Final price:", result);

console.assert(calculateDiscount(100, 20) === 80);
console.assert(calculateDiscount(200, 10) === 180);
