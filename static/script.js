// script.js

// Confirmation message before submitting feedback
document.addEventListener("DOMContentLoaded", function () {
    const feedbackForm = document.querySelector('form[action="/feedback"]');
    if (feedbackForm) {
        feedbackForm.addEventListener("submit", function (event) {
            const confirmSubmission = confirm("Are you sure you want to submit this feedback?");
            if (!confirmSubmission) {
                event.preventDefault();
            }
        });
    }

    // Table selection logic for Doctor and Nurse
    const roleForm = document.querySelector('form[action="/doctor_dashboard"], form[action="/nurse_dashboard"]');
    if (roleForm) {
        const tableSelect = document.querySelector('select[name="table"]');
        const rfidInput = document.querySelector('input[name="rfid_uid"]');

        rfidInput.addEventListener("input", function () {
            tableSelect.disabled = !rfidInput.value;
        });
    }
});
