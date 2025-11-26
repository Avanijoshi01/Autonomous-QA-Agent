# E-Shop Test Strategy

## Testing Objectives

1. Ensure all features work according to specifications
2. Validate form inputs and error handling
3. Verify cart calculations are accurate
4. Test discount code functionality
5. Confirm payment flow works correctly

## Test Priorities

### High Priority (P1)
- Cart total calculation accuracy
- Discount code validation (SAVE15, SAVE10)
- Form validation (name, email, address)
- Payment submission flow
- Shipping cost calculation

### Medium Priority (P2)
- Add to cart functionality
- Quantity updates
- Radio button selections
- Error message display
- Success message display

### Low Priority (P3)
- UI styling consistency
- Button states
- Layout responsiveness

## Test Types

### Functional Testing
- Feature functionality as per specifications
- Input validation
- Calculation accuracy
- State management

### Negative Testing
- Invalid discount codes
- Empty form submissions
- Invalid email formats
- Empty cart checkout attempts
- Boundary value testing (quantity = 0, negative numbers)

### UI Testing
- Error messages display correctly
- Success messages appear when expected
- Button colors match specifications
- Form layout is correct

## Test Data

### Valid Test Data
- Discount codes: SAVE15, SAVE10
- Email format: user@domain.com
- Shipping methods: standard, express
- Payment methods: credit, paypal

### Invalid Test Data
- Discount codes: INVALID, save15 (lowercase), SAVE20
- Email formats: invalid-email, @domain.com, user@
- Empty strings for required fields

## Test Coverage Requirements

### Cart Functionality
- Add single item
- Add multiple items
- Add same item multiple times
- Update quantity
- Calculate subtotal correctly

### Discount Functionality
- Apply valid code SAVE15 (15% off)
- Apply valid code SAVE10 (10% off)
- Apply invalid code
- Apply code with empty cart
- Verify discount applies before shipping

### Shipping Functionality
- Select standard shipping (free)
- Select express shipping ($10)
- Verify shipping added after discount

### Form Validation
- Submit with all fields empty
- Submit with invalid email
- Submit with missing name
- Submit with missing address
- Submit with valid data

### Payment Flow
- Complete successful payment
- Verify success message displays
- Verify pay button disables after success
- Attempt payment with empty cart

## Automation Strategy

### Selenium Test Scripts Should Cover
1. End-to-end happy path (add item → apply discount → fill form → pay)
2. Discount code validation (positive and negative)
3. Form validation (all required fields)
4. Cart calculation accuracy
5. Shipping method selection

### Test Script Requirements
- Use explicit waits for dynamic elements
- Verify element visibility before interaction
- Assert expected results after each action
- Handle both positive and negative scenarios
- Include meaningful test names and comments
