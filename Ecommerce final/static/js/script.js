function addToCart(id, name, price, image) {
    fetch('/add_to_cart', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({id, name, price, image})
    }).then(res => res.json()).then(data => {
        alert(`${name} added to cart!`);
        location.reload();
    });
}
