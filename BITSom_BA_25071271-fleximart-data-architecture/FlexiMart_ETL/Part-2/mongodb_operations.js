// Use FlexiMart database
use fleximart;

// --------------------------------------------------
// Operation 1: Load Data
// --------------------------------------------------
// Import products_catalog.json into MongoDB collection "products"
// Run this command in Command Prompt (NOT inside VS Code)
//
// mongoimport --db fleximart --collection products --file products_catalog.json --jsonArray

// --------------------------------------------------
// Operation 2: Basic Query
// --------------------------------------------------
// Find all Electronics products with price less than 50000
// Return only name, price, and stock

db.products.find(
  {
    category: "Electronics",
    price: { $lt: 50000 }
  },
  {
    name: 1,
    price: 1,
    stock: 1,
    _id: 0
  }
);

// --------------------------------------------------
// Operation 3: Review Analysis
// --------------------------------------------------
// Find products with average rating >= 4.0

db.products.aggregate([
  { $unwind: "$reviews" },
  {
    $group: {
      _id: "$name",
      average_rating: { $avg: "$reviews.rating" }
    }
  },
  {
    $match: {
      average_rating: { $gte: 4.0 }
    }
  }
]);

// --------------------------------------------------
// Operation 4: Update Operation
// --------------------------------------------------
// Add a new review to product "ELEC001"

db.products.updateOne(
  { product_id: "ELEC001" },
  {
    $push: {
      reviews: {
        user_id: "U999",
        username: "NewUser",
        rating: 4,
        comment: "Good value for money",
        date: new Date()
      }
    }
  }
);

// --------------------------------------------------
// Operation 5: Complex Aggregation
// --------------------------------------------------
// Calculate average price by category
// Return category, average price, and product count

db.products.aggregate([
  {
    $group: {
      _id: "$category",
      avg_price: { $avg: "$price" },
      product_count: { $sum: 1 }
    }
  },
  {
    $sort: { avg_price: -1 }
  }
]);
