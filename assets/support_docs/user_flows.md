# E-Shop User Flows

## Flow 1: Successful Purchase with Discount

### Steps
1. User lands on checkout page
2. User browses available products (Laptop, Wireless Mouse, USB-C Cable)
3. User clicks "Add to Cart" on Laptop ($999)
4. Cart updates to show Laptop with quantity 1
5. User enters discount code "SAVE15" in discount code field
6. User clicks "Apply" button
7. System displays "15% discount applied!" in green
8. Cart total updates to $849.15 (999 - 15%)
9. User selects "Express" shipping
10. Cart total updates to $859.15 (849.15 + 10)
11. User fills in customer details:
    - Name: "John Doe"
    - Email: "john@example.com"
    - Address: "123 Main St, City, State 12345"
12. User selects payment method (Credit Card or PayPal)
13. User clicks "Pay Now" button
14. System validates form (all fields valid)
15. System displays "Payment Successful!" message in green
16. Pay Now button becomes disabled

### Expected Results
- Cart total calculated correctly at each step
- Discount applied before shipping
- Form validation passes
- Success message displayed
- Button disabled after payment

## Flow 2: Failed Purchase - Invalid Email

### Steps
1. User adds Wireless Mouse to cart ($29)
2. User selects Standard shipping (free)
3. User fills in customer details:
    - Name: "Jane Smith"
    - Email: "invalid-email" (no @ or domain)
    - Address: "456 Oak Ave"
4. User clicks "Pay Now"
5. System validates form
6. System displays error: "Please enter a valid email" in red below email field
7. Payment does not process
8. Success message does not appear

### Expected Results
- Email validation catches invalid format
- Error message displayed in red
- Payment blocked
- User can correct and resubmit

## Flow 3: Invalid Discount Code

### Steps
1. User adds USB-C Cable to cart ($15)
2. User enters discount code "SAVE20" (invalid code)
3. User clicks "Apply"
4. System displays "Invalid discount code" in red
5. Cart total remains $15 (no discount applied)
6. User can try another code or proceed without discount

### Expected Results
- Invalid code rejected
- Error message displayed
- Total unchanged
- User can retry with valid code

## Flow 4: Empty Cart Checkout Attempt

### Steps
1. User lands on checkout page with empty cart
2. User fills in all customer details correctly
3. User clicks "Pay Now"
4. System checks cart
5. System displays alert: "Your cart is empty!"
6. Payment does not process

### Expected Results
- Empty cart detected
- Alert message shown
- Payment blocked
- User must add items before checkout

## Flow 5: Multiple Items with Quantity Changes

### Steps
1. User adds Laptop to cart ($999)
2. User adds Wireless Mouse to cart ($29)
3. Cart shows both items with quantity 1 each
4. Cart total: $1028
5. User changes Wireless Mouse quantity to 2
6. Cart total updates to $1057 (999 + 29*2)
7. User applies SAVE10 discount
8. Cart total updates to $951.30 (1057 - 10%)
9. User selects Express shipping
10. Cart total updates to $961.30 (951.30 + 10)
11. User completes form and pays successfully

### Expected Results
- Quantity changes reflected immediately
- Calculations accurate at each step
- Discount applied to subtotal
- Shipping added last

## Flow 6: Shipping Method Comparison

### Steps
1. User adds Laptop to cart ($999)
2. Standard shipping selected by default
3. Cart total: $999 (no shipping charge)
4. User switches to Express shipping
5. Cart total updates to $1009 (999 + 10)
6. User switches back to Standard
7. Cart total returns to $999

### Expected Results
- Standard shipping is free
- Express shipping adds $10
- Total updates immediately on selection change
- Default selection is Standard

## Common User Errors to Test

### Form Validation Errors
- Missing name → "Name is required"
- Missing email → "Please enter a valid email"
- Invalid email format → "Please enter a valid email"
- Missing address → "Address is required"

### Cart Errors
- Empty cart checkout → "Your cart is empty!"
- Quantity set to 0 or negative (should be prevented by input min=1)

### Discount Errors
- Wrong code → "Invalid discount code"
- Case sensitivity (save15 vs SAVE15)

## Edge Cases

1. **Multiple discount attempts**: User tries multiple codes (only last valid one should apply)
2. **Form correction**: User submits invalid form, sees errors, corrects, and resubmits successfully
3. **Rapid quantity changes**: User quickly changes quantities multiple times
4. **Payment button spam**: User clicks Pay Now multiple times (should be disabled after first success)
