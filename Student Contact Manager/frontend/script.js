
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('contactForm');
    const contactsTable = document.getElementById('contactsTable').getElementsByTagName('tbody')[0];

    form.addEventListener('submit', async (event) => {
        event.preventDefault();

        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const phone = document.getElementById('phone').value;

        const response = await fetch('/contacts', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, email, phone }),
        });

        const contact = await response.json();
        addContactToTable(contact);
        form.reset();
    });

    async function loadContacts() {
        const response = await fetch('/contacts');
        const contacts = await response.json();
        contacts.forEach(contact => addContactToTable(contact));
    }

    function addContactToTable(contact) {
        const row = contactsTable.insertRow();
        row.insertCell(0).innerText = contact.name;
        row.insertCell(1).innerText = contact.email;
        row.insertCell(2).innerText = contact.phone;
    }

    loadContacts();
});
