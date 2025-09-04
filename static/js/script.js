document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Phone number formatting
    const phoneInputs = document.querySelectorAll('input[type="tel"]');
    phoneInputs.forEach(function(input) {
        input.addEventListener('input', function(e) {
            const x = e.target.value.replace(/\D/g, '').match(/(\d{0,3})(\d{0,3})(\d{0,4})/);
            e.target.value = !x[2] ? x[1] : '(' + x[1] + ') ' + x[2] + (x[3] ? '-' + x[3] : '');
        });
    });
    
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            let isValid = true;
            const requiredFields = form.querySelectorAll('[required]');
            
            requiredFields.forEach(function(field) {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });
});

// Add these to your existing script.js

// Confirm before deleting
const deleteButtons = document.querySelectorAll('.btn-danger');
deleteButtons.forEach(function(button) {
    button.addEventListener('click', function(e) {
        if (!confirm('Are you sure you want to delete this contact? This action cannot be undone.')) {
            e.preventDefault();
        }
    });
});

// Enhance phone number display
function formatPhoneNumber(phone) {
    // Remove all non-digit characters
    const cleaned = ('' + phone).replace(/\D/g, '');
    
    // Check if the number length is correct for US format
    const match = cleaned.match(/^(\d{3})(\d{3})(\d{4})$/);
    
    if (match) {
        return '(' + match[1] + ') ' + match[2] + '-' + match[3];
    }
    
    return phone; // Return original if doesn't match expected format
}

// Format phone numbers on page load
document.addEventListener('DOMContentLoaded', function() {
    const phoneElements = document.querySelectorAll('.info-item a[href^="tel:"]');
    phoneElements.forEach(function(element) {
        const phoneNumber = element.getAttribute('href').replace('tel:', '');
        element.textContent = formatPhoneNumber(phoneNumber);
    });
});