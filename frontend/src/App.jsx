import "./App.css";

function FeatureCard({ title, description }) {
  return (
    <article className="card">
      <h3>{title}</h3>
      <p>{description}</p>
    </article>
  );
}

function App() {
  const city = "Vancouver";
  const temperature = 39;
  const neighbourhood = "Kitsilano";
  const coolingCentres = 3;
  const waterFountains = 8;
  const parks = 5;

  return (
    <main className="container">
      <header className="header">
        <h2>HeatShield</h2>
        <span>Vancouver, BC</span>
      </header>

      <section className="hero">
        <p className="label">YOUR LOCAL HEAT OVERVIEW</p>

        <h1>Plan your day in {city}.</h1>

        <p>
          Explore cooling locations, compare walking routes and discover local
          heat conditions.
        </p>
      </section>

      <section className="weather-card">
        <p>Example maximum temperature</p>

        <h2>{temperature}°C</h2>

        <p>Simulated weather data</p>
      </section>

      <section className="features">
        <FeatureCard
          title="Explore"
          description="Discover cooling centres, drinking fountains and nearby parks."
        />

        <FeatureCard
          title="CoolRoute"
          description="Compare walking routes by distance and estimated heat exposure."
        />

        <FeatureCard
          title="Plan My Day"
          description="Explore forecast temperatures for different times of the day."
        />

        <article className="card">
          <h3>My Neighbourhood</h3>

          <p>{neighbourhood}</p>
          <p>{coolingCentres} cooling centres</p>
          <p>{waterFountains} drinking fountains</p>
          <p>{parks} parks</p>
        </article>
      </section>

      <footer>Development prototype · Simulated data only</footer>
    </main>
  );
}

export default App;
