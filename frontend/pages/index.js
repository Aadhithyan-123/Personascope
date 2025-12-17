import { useEffect, useState } from 'react';
import axios from 'axios';

export default function Home() {
  const [data, setData] = useState('');

  useEffect(() => {
    axios.get('http://localhost:10000/api')  // Updated port
      .then(response => {
        setData(response.data.message);
      })
      .catch(error => {
        console.error('Error fetching data:', error);
      });
  }, []);

  return (
    <div>
      <h1>Welcome to NeuroVerge-X Mirage</h1>
      <p>Backend Response: {data}</p>
    </div>
  );
}