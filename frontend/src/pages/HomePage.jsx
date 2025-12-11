import DelayPredictor from '../components/DelayPredictor';

/**
 * HomePage Component
 * 
 * Main landing page that displays the delay prediction form.
 * This is the primary user interface for the logistics application.
 */
const HomePage = () => {
  return (
    <div className="home-page">
      <DelayPredictor />
    </div>
  );
};

export default HomePage;

