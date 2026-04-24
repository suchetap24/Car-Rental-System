import { useState } from "react";
import API from "../services/api";

function RentCar() {
  const [carId, setCarId] = useState("");
  const [user, setUser] = useState("");
  const [start, setStart] = useState("");
  const [end, setEnd] = useState("");

  const handleRent = async () => {
    try {
      const res = await API.post(`/rentals/${carId}/rent`, {
        user_name: user,
        start_date: start,
        end_date: end,
      });
      console.log("API response:", res.data);
      const rentalId = res.data.id;

      alert(`Car rented successfully! Rental ID: ${rentalId}`);
    } catch (err) {
      alert(err.response?.data?.detail || "Error");
    }
  };

  return (
    <div>
      <h2>Rent Car</h2>
      <input placeholder="Car ID" onChange={(e) => setCarId(e.target.value)} />
      <input placeholder="User Name" onChange={(e) => setUser(e.target.value)} />
      <input type="datetime-local" onChange={(e) => setStart(e.target.value)} />
      <input type="datetime-local" onChange={(e) => setEnd(e.target.value)} />
      <button onClick={handleRent}>Rent</button>
    </div>
  );
}

export default RentCar;