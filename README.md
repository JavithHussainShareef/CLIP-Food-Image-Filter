# CLIP Food Image Filter

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-orange.svg)](https://pytorch.org/)
[![Transformers](https://img.shields.io/badge/🤗%20Transformers-4.30%2B-yellow.svg)](https://huggingface.co/transformers/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/yourusername/CLIP-Food-Image-Filter.svg?style=social)](https://github.com/yourusername/CLIP-Food-Image-Filter/stargazers)

**An intelligent AI-powered system for automatic food image classification and filtering using OpenAI's CLIP model.**

## Overview

The CLIP Food Image Filter is a robust solution for automatically identifying and filtering food-related images from large datasets. Using OpenAI's CLIP (Contrastive Language-Image Pre-training) model, this tool can distinguish food images from non-food images with high accuracy across 100+ food categories including international cuisines, raw ingredients, prepared dishes, and beverages.

### Key Features

- **AI-Powered Classification**: Utilizes state-of-the-art CLIP-ViT-B-32 model for accurate food recognition
- **Structure Preservation**: Maintains original directory hierarchy in the filtered output
- **Adjustable Threshold**: Configurable confidence threshold (default: 0.60) for precision control
- **Multi-Cuisine Support**: 100+ food prompts covering international cuisines
- **Efficient Processing**: Handles large datasets with error resilience
- **Customizable**: Easy to modify food categories and parameters
- **No Database Required**: Works directly with image files

## Quick Start

### Prerequisites

- Python 3.8 or higher
- 4GB+ RAM (8GB+ recommended for large datasets)
- 2GB free disk space for model files

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/JavithHussainShareef/CLIP-Food-Image-Filter.git
cd CLIP-Food-Image-Filter
