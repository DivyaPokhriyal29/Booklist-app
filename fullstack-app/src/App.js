import React, { useEffect, useState } from 'react';
import axios from 'axios';
import BookList from './components/BookList';

function App() {
  const [books, setBooks] = useState([]);
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [id, setId] = useState('');

  const fetchBooks = async () => {
    const res = await axios.get('http://localhost:8000/books');
    setBooks(res.data);
  };

  const addBook = async () => {
    if (!id || !title || !author) return;
    await axios.post('http://localhost:8000/books', {
      id: Number(id),
      title,
      author,
    });
    fetchBooks();
    setId('');
    setTitle('');
    setAuthor('');
  };

  const deleteBook = async (id) => {
    await axios.delete(`http://localhost:8000/books/${id}`);
    fetchBooks();
  };

  useEffect(() => {
    fetchBooks();
  }, []);

  return (
    <div style={{ padding: '20px' }}>
      <h1>📚 Booklist App</h1>
      <input placeholder="ID" value={id} onChange={(e) => setId(e.target.value)} />
      <input placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} />
      <input placeholder="Author" value={author} onChange={(e) => setAuthor(e.target.value)} />
      <button onClick={addBook}>Add Book</button>

      <BookList books={books} deleteBook={deleteBook} />
    </div>
  );
}

export default App;
