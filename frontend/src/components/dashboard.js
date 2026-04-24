import { useEffect, useState } from "react";
import { Bar } from "react-chartjs-2";
import API from "../services/api";
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
} from "chart.js";

ChartJS.register(
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
);


function Dashboard() {
  const [stats, setStats] = useState({
  labels: [],
  values: []
})
  const [topModels, setTopModels] = useState({
  labels: [],
  values: []
});;;

  useEffect(() => {
    fetchStats();

    // auto refresh every 5 seconds
    const interval = setInterval(fetchStats, 5000);
    return () => clearInterval(interval);

  }, []);

  const fetchStats = async () => {
    try {
      const carsRes = await API.get("/cars/");
      const rentalsRes = await API.get("/rentals/");

      const cars = carsRes.data;
      const rentals = rentalsRes.data;

      // Step 1: Map car_id → make
      const carIdToMake = {};
      cars.forEach(car => {
        carIdToMake[car.id] = car.make;
      });

      // Step 2: Count rentals per MAKE
      const makeCounts = {};

      rentals.forEach(r => {
        const make = carIdToMake[r.car_id];
        makeCounts[make] = (makeCounts[make] || 0) + 1;
      });

      // Step 3: Unique makes
      const uniqueMakes = [...new Set(cars.map(car => car.make))];

      // Step 4: Values per make
      const values = uniqueMakes.map(make => makeCounts[make] || 0);

      setStats({
        labels: uniqueMakes,
        values: values
      });

      // Count rentals per MODEL
    const carIdToModel = {};
    cars.forEach(car => {
      carIdToModel[car.id] = car.model;
    });

    const modelCounts = {};

    rentals.forEach(r => {
      const model = carIdToModel[r.car_id];
      modelCounts[model] = (modelCounts[model] || 0) + 1;
    });

    // Convert to array + sort
    const sortedModels = Object.entries(modelCounts)
      .sort((a, b) => b[1] - a[1])  // descending
      .slice(0, 3);                 // top 3

    setTopModels({
      labels: sortedModels.map(item => item[0]),
      values: sortedModels.map(item => item[1])
    });

    } catch (err) {
      console.error("Error fetching stats:", err);
    }
  };

  const data = {
    labels: stats.labels || [],
    datasets: [
      {
        label: "Rentals per Make",
        data: stats.values || [],
        backgroundColor: (stats.labels || []).map(make => {
          switch (make.toLowerCase()) {
            case "toyota": return "lightblue";
            case "honda": return "red";
            case "hyundai": return "green";
            case "kia": return "purple";
            case "maruti": return "orange";
            default: return "gray";
          }
        })
      }
    ]
  };

  const topModelData = {
    labels: topModels.labels,
    datasets: [
      {
        label: "Top 3 Models",
        data: topModels.values,
        backgroundColor: ["Purple", "Blue", "Green"]
      }
    ]
  };  
  return (
    <div>
      <h2>Dashboard</h2>
      {/* First Chart */}
      <h3>Rentals Count</h3>
      <div style={{ width: "400px", height: "300px" }}>
        <Bar key={JSON.stringify(stats)} data={data} 
        options={{
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          }
        }}/>
      </div>      
    {/* Second Chart */}
    <div style={{ marginTop: "30px", width: "400px", height: "300px" }}>
      <h3>Top 3 Most Rented Models</h3>
      <Bar
        key={JSON.stringify(topModels)}
        data={topModelData}
        options={{
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          }
        }}
      />
    </div>      
    </div>

    
  );
}

export default Dashboard;