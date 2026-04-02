#!/usr/bin/env bun

import { spawnSync } from "node:child_process";

const author = "allanyiin";
const searchResult = spawnSync("npm", ["search", author, "--json", "--searchlimit=100"], {
  encoding: "utf8",
  maxBuffer: 1024 * 1024 * 10,
});

if (searchResult.error) {
  throw searchResult.error;
}

if (searchResult.status !== 0) {
  throw new Error(searchResult.stderr || `npm search failed with exit code ${searchResult.status}`);
}

const parsed = JSON.parse(searchResult.stdout || "[]");
const packages = parsed
  .filter((item) => item?.publisher?.username === author && item?.name && item?.version)
  .map((item) => ({ name: item.name, version: item.version }))
  .filter((item, index, array) => array.findIndex((candidate) => candidate.name === item.name) === index)
  .sort((left, right) => left.name.localeCompare(right.name));

if (packages.length === 0) {
  console.log(`No packages found for ${author}.`);
  process.exit(0);
}

const specs = packages.map(({ name, version }) => `${name}@${version}`);

console.log(`Found ${packages.length} package(s) for ${author}:`);
for (const spec of specs) {
  console.log(`- ${spec}`);
}

const installResult = spawnSync("bun", ["install", "--exact", ...specs], {
  stdio: "inherit",
  encoding: "utf8",
});

if (installResult.error) {
  throw installResult.error;
}

if (installResult.status !== 0) {
  throw new Error(`bun install failed with exit code ${installResult.status}`);
}