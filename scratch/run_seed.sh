#!/bin/bash
export $(grep -v '^#' .env | xargs)
export $(grep -v '^#' .env.local | xargs)
npx tsx src/lib/db/seed.ts
