
const express = require('express');
const { MongoClient } = require('mongodb');
const app = express();
const port = 3000;

const url = 'mongodb://localhost:27017';
const dbName = 'studentContactsDB';
let db;

MongoClient.connect(url, { useUnifiedTopology: true }, (err, client) => {
    if (err) throw err;
    db = client.db(dbName);
    console.log(`Connected to database: ${dbName}`);
});

app.use(express.json());
const path = require('path');
app.use(express.static(path.join(__dirname, '..', 'frontend')));

app.post('/contacts', (req, res) => {
    const contact = req.body;
    db.collection('contacts').insertOne(contact, (err, result) => {
        if (err) throw err;
        res.status(201).send(result.ops[0]);
    });
});

app.get('/contacts', (req, res) => {
    db.collection('contacts').find({}).toArray((err, contacts) => {
        if (err) throw err;
        res.status(200).send(contacts);
    });
});

app.listen(port, () => {
    console.log(`Server is running on http://localhost:${port}`);
});
