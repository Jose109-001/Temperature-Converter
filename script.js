/**
 * Temperature Converter - JavaScript
 * Converts Celsius to Fahrenheit
 */

// Get references to the DOM elements
const celsiusInput = document.getElementById('celsiusInput');
const convertButton = document.getElementById('convertButton');
const resultLabel = document.getElementById('resultLabel');

/**
 * Converts the Celsius input to Fahrenheit and updates the result label
 */
function convertTemperature() {
    try {
        const celsiusStr = celsiusInput.value.trim();
        
        // Attempt to convert the input to a number
        const celsius = parseFloat(celsiusStr);
        
        // Check if the conversion was successful
        if (isNaN(celsius)) {
            throw new Error('Invalid number');
        }
        
        // Fahrenheit formula: F = (C * 9/5) + 32
        const fahrenheit = (celsius * 9 / 5) + 32;
        
        // Update the result label with the calculated value
        resultLabel.textContent = `${celsius.toFixed(2)} °C is equal to ${fahrenheit.toFixed(2)} °F`;
        resultLabel.className = 'success';
        
    } catch (error) {
        // Handle non-numeric input gracefully
        resultLabel.textContent = 'Error: Please enter a valid number.';
        resultLabel.className = 'error';
    }
}

/**
 * Setup event listeners
 */
function setupConnections() {
    // Connect the button's click event to the conversion function
    convertButton.addEventListener('click', convertTemperature);
    
    // Also allow conversion by pressing Enter key in the input field
    celsiusInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            convertTemperature();
        }
    });
}

// Initialize event listeners when the DOM is fully loaded
document.addEventListener('DOMContentLoaded', setupConnections);
