#!/bin/bash

# Setup script for Offline LeetCode Environment

echo "🚀 Setting up Offline LeetCode Environment..."
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $python_version detected"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install required packages
echo "📚 Installing required packages..."
pip install --upgrade pip

# Check if all required files exist
echo "🔍 Checking required files..."

required_files=("runner.py" "simple_runner.py" "README.md")
missing_files=()

for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file (missing)"
        missing_files+=("$file")
    fi
done

# Check for solution files
solution_count=$(ls -1 *.py 2>/dev/null | grep -v "runner.py\|simple_runner.py\|__init__.py" | wc -l)
echo "📊 Found $solution_count solution files"

# Check for test case files
testcase_count=$(ls -1 *.testcases.txt 2>/dev/null | wc -l)
echo "🧪 Found $testcase_count test case files"

echo ""
echo "🎯 Quick Start Guide:"
echo "====================="
echo ""
echo "1. Test a single problem:"
echo "   python simple_runner.py TwoSum"
echo ""
echo "2. Test all problems:"
echo "   python runner.py"
echo ""
echo "3. View detailed documentation:"
echo "   cat README.md"
echo ""

if [ ${#missing_files[@]} -eq 0 ]; then
    echo "🎉 Setup complete! You're ready to start coding."
    echo ""
    echo "💡 Try running: python simple_runner.py TwoSum"
else
    echo "⚠️  Some files are missing. Please check the missing files above."
fi

echo ""
echo "📚 For more information, see README.md"
echo "🔧 To activate the environment later, run: source venv/bin/activate"
