import CarList from "./components/CarList";
import RentCar from "./components/RentCar";
import CancelRental from "./components/CancelRental";
import Dashboard from "./components/dashboard";

function App() {
  return (
    <div style={{ display: "flex", gap: "20px" }}>

      {/* LEFT SIDE */}
      <div style={{ flex: 2 }}>
        <h1>Car Rental System</h1>
        <CarList />
        <RentCar />
        <CancelRental />
      </div>

      {/* RIGHT SIDE */}
      <div style={{ flex: 3 }}>
        <Dashboard />
      </div>

    </div>
  );
}

export default App;