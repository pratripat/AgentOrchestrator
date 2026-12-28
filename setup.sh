
#!/usr/bin/env bash

set -Eeuo pipefail

# Always run from the project directory
cd "$(dirname "${BASH_SOURCE[0]}")"

VENV_DIR="venv"
PYTHON="${PYTHON:-python3}"

# ------------------------------------------
# Creating virtual environment
echo "------------------------------------------"
echo "Setting up virtual environment..."

if [[ ! -x "$VENV_DIR/bin/python" ]]; then
  "$PYTHON" -m venv "$VENV_DIR"
  echo "Created virtual environment"
else
  echo "Virtual environment already exists"
fi

# ------------------------------------------
# Installing requirements
echo "------------------------------------------"
echo "Installing requirements..."

if [[ ! -f requirements.txt ]]; then
  echo "Error: requirements.txt not found!"
  exit 1
fi

"$VENV_DIR/bin/python" -m pip install -r requirements.txt

# ------------------------------------------
# Setting up .env
echo "------------------------------------------"
echo "Setting up .env file..."

touch .env
chmod 600 .env

echo "Checking API keys..."

keys=(
  GEMINI_API_KEY
  TAVILY_API_KEY
)

for key in "${keys[@]}"; do

  # Check whether the key has a non-empty value
  if grep -qE "^${key}=.+$" .env; then
    echo "✅ $key already configured"
    continue
  fi

  # Collect missing key
  if [[ ! -t 0 ]]; then
    echo "Error: Cannot request API key without terminal input."
    exit 1
  fi

  API_KEY=""
  read -r -s -p "Enter your ${key}: " API_KEY
  echo

  if [[ -n "$API_KEY" ]]; then
    # Remove any existing empty entry to avoid duplicate keys
    sed -i "/^${key}=/d" .env

    printf '%s=%s\n' "$key" "$API_KEY" >> .env
    echo "✅ $key saved"
  else
    echo "❌ Empty key. Skipping $key"
  fi

done

# ------------------------------------------
# Setup complete
echo "------------------------------------------"
echo "Setup done!"

# ------------------------------------------
# Run application
echo "Starting application..."
exec "$VENV_DIR/bin/python" main.py
