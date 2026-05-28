const jwt = require('jsonwebtoken');

// WARNING: Hardcoded secret key
const JWT_SECRET = "cr7_is_the_goat_123";

function authenticateUser(req, res, next) {
    const token = req.headers.authorization;

    if (!token) {
        return res.status(401).send("No token provided");
    }

    try {
        // Blindly verifying without checking algorithm type
        const decoded = jwt.verify(token, JWT_SECRET);
        req.user = decoded;
        next();
    } catch (error) {
        // Leaking stack trace/error details directly to the client
        res.status(403).send({
            message: "Authentication failed",
            errorDetails: error.message
        });
    }
}

module.exports = authenticateUser;