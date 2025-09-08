import { useState, useEffect } from 'react'
import axios from 'axios';
import ProductTable from './components/ProductTable';

import './App.css';

function App() {

  const [data, setData] = useState([])

  const fetchData = async () => {
    try{
      const response = await axios.get(`${import.meta.env.VITE_API_URL}`)
      setData(response.data)
    }
    catch(error){
      console.log('error')
    }
  }

  async function addNewProduct() {
    
    const newItem = {
        "name": "Lux Soap",
        "price": 50.0,
        "quantity": 1,
        "category": "body soap",
        "expiry_date": "2026-08-31",
        "mode_of_payment": "cash",
        "description": "Lux soap is very good for skin. Superb soap to be used for bathing",
        "notes": "",
        "is_expensive": false
    };

    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}`, newItem, {
        headers: {
          'Content-Type': 'application/json',
        },
      });

      setData(prev => [...prev, response.data]);

    } 
    catch (error) {
      console.error('Error adding item:', error);
    }

    fetchData()
  }

  // update the product

  async function updateProduct(productId, updatedProduct) {
    try {
      const response = await axios.put(
        `${import.meta.env.VITE_API_URL}/${productId}`,
        updatedProduct,
        {
          headers: {
            'Content-Type': 'application/json',
          },
        }
      );
      // Update the local state with the updated product
      setData(prev =>
        prev.map(item => (item.id === productId ? response.data : item))
      );
    } catch (error) {
      console.error('Error updating product:', error);
    }
  }


  ///////////////////////


  useEffect( () => {

      fetchData()

  }, [])

  return (
    <>
<div>
  <button onClick={addNewProduct}>Add a Product</button>

    <ProductTable updateProduct={updateProduct} />

 </div>

    </>
  )
}

export default App
