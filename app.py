from flask import Flask

app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vignesh Bike Showroom</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #0f0c29;
    color: #fff;
  }
  nav {
    display: flex; justify-content: space-between; align-items: center;
    padding: 18px 6%; background: rgba(0,0,0,.35);
  }
  nav .logo { font-size: 1.5rem; font-weight: 800; letter-spacing: 1px; }
  nav .logo span { color: #ff3d71; }
  nav ul { list-style: none; display: flex; gap: 24px; }
  nav a { color: #ddd; text-decoration: none; font-weight: 600; }
  nav a:hover { color: #ffd23f; }
  .hero {
    text-align: center; padding: 90px 6% 80px;
    background: linear-gradient(135deg, #ff3d71, #ff8a00, #ffd23f, #00c9a7, #3a7bff);
    background-size: 300% 300%;
    animation: flow 10s ease infinite;
  }
  @keyframes flow { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
  .hero h1 { font-size: 3rem; text-shadow: 0 4px 14px rgba(0,0,0,.35); }
  .hero p { margin: 14px 0 28px; font-size: 1.2rem; }
  .hero .bike { font-size: 5rem; display: inline-block; animation: ride 3s ease-in-out infinite; }
  @keyframes ride { 0%,100%{transform:translateX(-40px)} 50%{transform:translateX(40px)} }
  .btn {
    display: inline-block; padding: 14px 32px; border-radius: 40px;
    background: #fff; color: #ff3d71; font-weight: 800; text-decoration: none;
    box-shadow: 0 6px 18px rgba(0,0,0,.3);
  }
  .btn:hover { background: #ffd23f; color: #222; }
  h2.title { text-align: center; font-size: 2rem; margin: 50px 0 28px; }
  .grid {
    display: grid; gap: 24px; padding: 0 6% 40px;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  }
  .card {
    border-radius: 18px; padding: 26px; text-align: center; color: #fff;
    box-shadow: 0 10px 24px rgba(0,0,0,.4); transition: transform .25s;
  }
  .card:hover { transform: translateY(-8px) scale(1.03); }
  .card .icon { font-size: 4rem; }
  .card h3 { margin: 10px 0 6px; font-size: 1.4rem; }
  .card .type { opacity: .9; font-size: .95rem; }
  .card .price { margin: 14px 0; font-size: 1.5rem; font-weight: 800; }
  .card button {
    border: 0; padding: 10px 24px; border-radius: 30px; font-weight: 700;
    background: rgba(255,255,255,.95); cursor: pointer;
  }
  .c1 { background: linear-gradient(135deg, #ff3d71, #ff8a00); }
  .c2 { background: linear-gradient(135deg, #00c9a7, #3a7bff); }
  .c3 { background: linear-gradient(135deg, #8e2de2, #ff3d71); }
  .c4 { background: linear-gradient(135deg, #f7971e, #ffd200); color: #222; }
  .c1 button { color: #ff3d71; } .c2 button { color: #3a7bff; }
  .c3 button { color: #8e2de2; } .c4 button { color: #c77700; }
  .features {
    display: grid; gap: 20px; padding: 10px 6% 50px;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); text-align: center;
  }
  .features div { background: #1b1740; border-radius: 14px; padding: 22px; border-top: 4px solid #ffd23f; }
  .features div:nth-child(2) { border-color: #00c9a7; }
  .features div:nth-child(3) { border-color: #ff3d71; }
  .features div:nth-child(4) { border-color: #3a7bff; }
  .features .f-icon { font-size: 2.2rem; }
  footer { text-align: center; padding: 24px; background: rgba(0,0,0,.45); color: #bbb; }
</style>
</head>
<body>
  <nav>
    <div class="logo">Vignesh <span>Bike</span> Showroom</div>
    <ul>
      <li><a href="#bikes">Bikes</a></li>
      <li><a href="#why">Why Us</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
  </nav>

  <section class="hero">
    <div class="bike">&#127949;</div>
    <h1>Ride Your Dream Today</h1>
    <p>Sports bikes, cruisers, scooters and cycles, all under one roof.</p>
    <a class="btn" href="#bikes">View Collection</a>
  </section>

  <h2 class="title" id="bikes">Our Collection</h2>
  <section class="grid">
    <div class="card c1">
      <div class="icon">&#127949;</div>
      <h3>Thunder RS 200</h3>
      <div class="type">Sports Bike</div>
      <div class="price">Rs. 1,85,000</div>
      <button>Book Test Ride</button>
    </div>
    <div class="card c2">
      <div class="icon">&#128693;</div>
      <h3>Trail Blazer</h3>
      <div class="type">Mountain Cycle</div>
      <div class="price">Rs. 28,500</div>
      <button>Book Test Ride</button>
    </div>
    <div class="card c3">
      <div class="icon">&#128757;</div>
      <h3>Urban Zip</h3>
      <div class="type">Electric Scooter</div>
      <div class="price">Rs. 1,10,000</div>
      <button>Book Test Ride</button>
    </div>
    <div class="card c4">
      <div class="icon">&#127949;</div>
      <h3>Royal Cruiser 350</h3>
      <div class="type">Cruiser Bike</div>
      <div class="price">Rs. 2,05,000</div>
      <button>Book Test Ride</button>
    </div>
  </section>

  <h2 class="title" id="why">Why Choose Us</h2>
  <section class="features">
    <div><div class="f-icon">&#128176;</div><h3>Easy EMI</h3><p>Low-interest finance options</p></div>
    <div><div class="f-icon">&#128295;</div><h3>Free Service</h3><p>First 3 services free</p></div>
    <div><div class="f-icon">&#127942;</div><h3>Genuine Bikes</h3><p>100% authorised dealer</p></div>
    <div><div class="f-icon">&#128666;</div><h3>Home Delivery</h3><p>Delivered to your doorstep</p></div>
  </section>

  <footer id="contact">
    &#128205; Chennai, Tamil Nadu &nbsp;|&nbsp; &#128222; +91 98765 43210 &nbsp;|&nbsp;
    Deployed with Jenkins, Docker and Terraform on AWS
  </footer>
</body>
</html>"""


@app.route("/")
def home():
    return PAGE


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
