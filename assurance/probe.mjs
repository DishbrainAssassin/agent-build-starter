import {readFileSync} from "node:fs";
import {status} from "../src/status.mjs";
const {lastSuccess, now, maxAge} = JSON.parse(readFileSync(0, "utf8"));
console.log(JSON.stringify(status(lastSuccess, now, maxAge)));
