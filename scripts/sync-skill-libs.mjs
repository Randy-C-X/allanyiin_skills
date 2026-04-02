#!/usr/bin/env bun

import { cp, mkdir, readdir, rm } from "node:fs/promises";
import path from "node:path";

const projectRoot = process.cwd();
const packagesRoot = path.join(projectRoot, "node_modules", "@allanyiin");
const skillsRoot = path.join(projectRoot, "skills");

async function findSkillDirectory(directoryPath) {
  const entries = await readdir(directoryPath, { withFileTypes: true });

  for (const entry of entries) {
    const entryPath = path.join(directoryPath, entry.name);

    if (entry.isFile() && entry.name === "SKILL.md") {
      return directoryPath;
    }

    if (entry.isDirectory()) {
      const nestedSkillDirectory = await findSkillDirectory(entryPath);

      if (nestedSkillDirectory) {
        return nestedSkillDirectory;
      }
    }
  }

  return null;
}

await mkdir(skillsRoot, { recursive: true });

const packageEntries = await readdir(packagesRoot, { withFileTypes: true });
const packageNames = packageEntries.filter((entry) => entry.isDirectory()).map((entry) => entry.name);

let checkedCount = 0;
let validSkillCount = 0;

for (const packageName of packageNames) {
  checkedCount += 1;

  const packageDirectory = path.join(packagesRoot, packageName);
  const skillDirectory = await findSkillDirectory(packageDirectory);

  if (!skillDirectory) {
    continue;
  }

  validSkillCount += 1;

  const targetDirectory = path.join(skillsRoot, packageName);
  await rm(targetDirectory, { recursive: true, force: true });
  await cp(skillDirectory, targetDirectory, { recursive: true });

  console.log(`copied ${packageName}: ${path.relative(packageDirectory, skillDirectory) || "."} -> skills/${packageName}`);
}

console.log(`檢查到 ${checkedCount} 個，有效SKILL ${validSkillCount} 個`);