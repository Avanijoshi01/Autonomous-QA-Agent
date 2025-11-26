# E-Shop Product Specifications

## Discount Codes

### Valid Discount Codes
- **SAVE15**: Applies a 15% discount to the cart subtotal
- **SAVE10**: Applies a 10% discount to the cart subtotal

### Discount Rules
1. Discount codes are case-sensitive
2. Only one discount code can be applied per order
3. Discount is applied to the subtotal before shipping costs
4. Invalid codes should display an error message: "Invalid discount code"
5. Valid codes should display a success message: "X% discount applied!"

## Shipping Options

### Standard Shipping
- Cost: Free ($0)
- Default selection
- Delivery time: 5-7 business days

### Express Shipping
- Cost: $10
- Delivery time: 1-2 business days
- Added to the total after discount is applied

## Products

### Available Products
1. **Laptop**
   - Price: $999
   - Product ID: 1
   - Category: Electronics

2. **Wireless Mouse**
   - Price: $29
   - Product ID: 2
   - Category: Accessories

3. **USB-C Cable**
   - Price: $15
   - Product ID: 3
   - Category: Accessories

## Cart Functionality

### Add to Cart
- Users can add products to cart by clicking "Add to Cart" button
- If product already exists in cart, quantity should increment
- Cart should display product name, price, and quantity

### Quantity Management
- Users can modify quantity using number input
- Minimum quantity: 1
- Quantity changes should update total immediately

### Cart Total Calculation
1. Calculate subtotal (sum of all items × quantities)
2. Apply discount if valid code entered
3. Add shipping cost based on selected method
4. Display final total

## Payment Methods

### Supported Payment Methods
- Credit Card (default)
- PayPal

### Payment Processing
- Payment button should be enabled only when form is valid
- On successful payment, display "Payment Successful!" message
- Payment button should be disabled after successful payment
