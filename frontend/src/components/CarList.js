import { useEffect, useState } from "react";
import API from "../services/api";

function CarList() {
  const [cars, setCars] = useState([]);
  const [filteredCars, setFilteredCars] = useState([]);
  const [makeFilter, setMakeFilter] = useState("");
  const [yearFilter, setYearFilter] = useState("");
  const [priceFilter, setPriceFilter] = useState("");

  useEffect(() => {
    fetchCars();
  }, []);

  const fetchCars = async () => {
  try {
    const res = await API.get("/cars/");
    console.log("Cars from API:", res.data);   
    setCars(res.data);
    setFilteredCars(res.data);
  } catch (error) {
    console.error("Error fetching cars:", error); 
  }
};

useEffect(() => {
  let data = cars;

  // Model filter
  if (makeFilter) {
    data = data.filter(car =>
      car.make.toLowerCase().includes(makeFilter.toLowerCase())
    );
  }

  // Year filter
  if (yearFilter) {
    data = data.filter(car =>
      car.year.toString().includes(yearFilter)
    );
  }

  // Price filter
  if (priceFilter) {
    data = data.filter(car =>
      car.daily_rate <= parseInt(priceFilter)
    );
  }

  setFilteredCars(data);

}, [makeFilter, yearFilter, priceFilter, cars]);

  return (
    <div>
      {/* <h2>Available Cars</h2> */}
      {/* {cars.map((car) => (
        <div key={car.id}>
          {car.id} {car.make} {car.model} ({car.year}) - ₹{car.daily_rate}
        </div>
      ))} */}
    <div>
      <h2>Available Cars</h2>

      {/* Filters */}
      <div style={{ marginBottom: "10px" }}>
        <input
        placeholder="Filter by Make"
        onChange={(e) => setMakeFilter(e.target.value)}
      />

        <input
          placeholder="Filter by Year"
          onChange={(e) => setYearFilter(e.target.value)}
        />

        <input
          placeholder="Max Price"
          type="number"
          onChange={(e) => setPriceFilter(e.target.value)}
        />
      </div>

      {/* Table */}
      <table border="1" cellPadding="8">
        <thead>
          <tr>
            <th>ID</th>
            <th>Make</th>
            <th>Model</th>
            <th>Year</th>
            <th>Price</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {filteredCars.map((car) => (
            <tr key={car.id}>
              <td>{car.id}</td>
              <td>{car.make}</td>
              <td>{car.model}</td>
              <td>{car.year}</td>
              <td>₹{car.daily_rate}</td>
              <td style={{ color: car.available ? "green" : "red" }}>
                {car.available ? "Available" : "Rented"}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
    </div>
  );
}

export default CarList;