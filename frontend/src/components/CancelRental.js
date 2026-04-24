import { useState } from "react";
import API from "../services/api";

function CancelRental() {
  const [rentalId, setRentalId] = useState("");

  const handleCancel = async () => {
    try {
      await API.delete(`/rentals/${rentalId}`);
      alert("Rental cancelled");
    } catch (err) {
      alert("Error cancelling rental");
    }
  };

  return (
    <div>
      <h2>Cancel Rental</h2>
      <input
        placeholder="Rental ID"
        onChange={(e) => setRentalId(e.target.value)}
      />
      <button onClick={handleCancel}>Cancel</button>
    </div>
  );
}

export default CancelRental;