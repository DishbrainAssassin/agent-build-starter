set -eu
node --test tests/*.test.mjs
node --test assurance/baseline/*.test.mjs
