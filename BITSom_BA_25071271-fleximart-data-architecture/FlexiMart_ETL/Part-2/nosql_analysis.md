## Section A: Limitations of RDBMS

Relational databases like MySQL work well with structured and uniform data but struggle with highly diverse product catalogs like FlexiMart’s. In the given dataset, electronics products store specifications such as RAM, processor, battery, and screen size, while fashion products store sizes, material, fit, and color. In an RDBMS, all these attributes must be stored as columns, resulting in many NULL values and wasted storage.

Frequent schema changes are another challenge. Adding new product categories or attributes (for example, adding “refresh_rate” for TVs or “care_instructions” for clothing) requires altering table structures, which is risky and time-consuming.

Storing customer reviews is also inefficient in relational databases. Reviews must be placed in a separate table and joined with products, increasing query complexity and reducing performance when the number of reviews grows.

## Section B: NoSQL Benefits

MongoDB solves these issues using a flexible, document-based schema. Each product document can store its own structure, allowing electronics to have detailed technical specifications while fashion products store clothing-related attributes without any schema changes.

MongoDB supports embedded documents, which allows customer reviews to be stored directly inside the product document. This makes it easy and efficient to retrieve product details along with reviews in a single query.

Horizontal scalability is another advantage of MongoDB. As FlexiMart’s product catalog grows, MongoDB can scale across multiple servers using sharding. This ensures high performance and availability while handling large volumes of diverse product data efficiently.

## Section C: Trade-offs

One disadvantage of MongoDB is weaker support for complex relational constraints such as foreign keys, which makes enforcing data relationships more difficult compared to MySQL. This can lead to data inconsistency if not handled carefully at the application level.

Another drawback is transaction handling. Although MongoDB supports transactions, relational databases like MySQL are still better suited for applications requiring strict ACID compliance, such as financial systems. Additionally, MongoDB may consume more storage due to data duplication in embedded documents.
