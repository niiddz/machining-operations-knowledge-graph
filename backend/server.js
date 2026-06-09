const express = require("express");
const fs = require("fs");
const path = require("path");
const csv = require("csv-parser");
const cors = require("cors");
const { exec } = require("child_process");

const app = express();

app.use(cors());
app.use(express.json());

// =========================================================
// HELPER FUNCTION
// =========================================================

function cleanValue(value) {

    if (!value) return "No information available";

    return String(value)
        .replace(/[\[\]\{\}]/g, "")
        .replace(/'/g, "")
        .replace(/"/g, "")
        .replace(/\\/g, "")
        .replace(/\s+/g, " ")
        .trim()
        .substring(0, 250);

}

// =========================================================
// GENERATE DESCRIPTION
// =========================================================

function generateDescription(data) {

    if (data.type === "parameter") {
        return `${data.name} related machining information`;
    }

    if (data.type === "tool") {
        return `Tool used during ${data.operation}`;
    }

    if (data.type === "gd_t") {
        return `GD&T specification for machining accuracy`;
    }

    if (data.type === "tolerance") {
        return `Tolerance information for machining process`;
    }

    return "Machining operation information";

}

// =========================================================
// RUN AI PIPELINE
// =========================================================

app.post("/run", (req, res) => {

    const { operation } = req.body;

    console.log("=================================");
    console.log("NEW REQUEST RECEIVED");
    console.log("Operation:", operation);
    console.log("=================================");

    if (!operation) {

        return res.status(400).json({

            success: false,
            error: "Operation is required"

        });

    }

    const safeName = operation
        .replace(/\s+/g, "_")
        .toLowerCase();

    const csvPath = path.join(
        __dirname,
        "outputs",
        `${safeName}.csv`
    );

    // =====================================================
    // READ CSV FUNCTION
    // =====================================================

    const readCSVAndSend = () => {

        let results = [];

        fs.createReadStream(csvPath)

            .pipe(csv())

            .on("data", (data) => {

                results.push({

                    operation: data.operation || operation,

                    type: data.type || "parameter",

                    name: data.name || "Unknown",

                    value: data.value || "No Value",

                    clean_value: cleanValue(data.value),

                    description: generateDescription(data)

                });

            })

            .on("end", () => {

                console.log("TOTAL RESULTS:", results.length);

                res.json({

                    success: true,

                    operation,

                    count: results.length,

                    data: results

                });

            })

            .on("error", (err) => {

                console.log(err);

                res.status(500).json({

                    success: false,
                    error: "CSV Read Error"

                });

            });

    };

    // =====================================================
    // CHECK CACHE
    // =====================================================

    if (fs.existsSync(csvPath)) {

        console.log("READING FROM CACHE");

        return readCSVAndSend();

    }

    // =====================================================
    // RUN PYTHON
    // =====================================================

    const pythonCommand = `python ..\\main.py "${operation}"`;

    console.log("RUNNING:", pythonCommand);

    exec(

        pythonCommand,

        (error, stdout, stderr) => {

            if (error) {

                console.log("PYTHON ERROR:");
                console.log(stderr || error);

                return res.status(500).json({

                    success: false,
                    error: "Python execution failed"

                });

            }

            console.log(stdout);

            // =============================================
            // IF CSV NOT GENERATED
            // =============================================

            if (!fs.existsSync(csvPath)) {

                console.log("CSV NOT FOUND");

                return res.json({

                    success: true,

                    operation,

                    data: [

                        {

                            type: "info",

                            name: operation,

                            description:
                                "Operation searched successfully",

                            value:
                                "No structured data found yet for this operation."

                        }

                    ]

                });

            }

            // =============================================
            // READ GENERATED CSV
            // =============================================

            readCSVAndSend();

        }

    );

});

// =========================================================
// HEALTH CHECK
// =========================================================

app.get("/", (req, res) => {

    res.send("Backend running successfully");

});

// =========================================================
// START SERVER
// =========================================================

app.listen(5000, () => {

    console.log("=================================");
    console.log("Server running on port 5000");
    console.log("=================================");

});