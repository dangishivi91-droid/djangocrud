import { useState, useEffect } from 'react'

export default function App() {
  let [foodItems, setFoodItems] = useState([]);

  async function getData() {
    try {
      let res = await fetch("http://127.0.0.1:8000/food/menu");
      let json = await res.json();
      setFoodItems(json.res || json.data || []);
    } catch (err) {
      console.error("Failed to fetch menu items:", err);
    }
  }

  useEffect(() => {
    getData();
  }, []);

  return (
    <div>

      <div id="Heading">
        <h2>Food App:</h2>
      </div>

      <div id="Grid">
        {
          foodItems.map((f) => (
            <div className="Card" key={f.id}>
              <img src={f.image} alt={f.name} />
              <h3>{f.name}</h3>
              <p>{f.price}</p>
            </div>
          ))
        }
      </div>

    </div>
  )
}
