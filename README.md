# Daily Dhikr 

A lightweight Windows application that displays recurring desktop notifications with Islamic Dhikr (remembrance of Allah).

##  Features

- Displays a desktop notification with a daily Dhikr.
- Automatically repeats notifications every 30 minutes.
- Lightweight and runs quietly in the background.
- Can launch automatically when Windows starts.
- Simple and easy to customize.

##  Preview

![[./2026-12-24 16_05_39-.png]]

##  Installation

### Requirements

- Windows
- Python 3.8 or later
- winotify lib

### Setup


bash

```bash
git clone https://github.com/AbdoWldFiad/Daily-Dhikr.git

cd Daily-Dhikr

pip install winotify

pythonw Zekr.pyw
```


## ⚙️ Configuration

You can customize the notification interval and message by editing these variables in `Zekr.pyw`:


```python
MESSAGE = "اللهم صل وسلم وبارك على سيدنا محمد"
INTERVAL_MINUTES = 30
```

## Run on Windows Startup

To launch Daily Dhikr automatically:

1. Press `Win + R`.
2. Type `shell:startup`.
3. Create a shortcut to `Zekr.pyw`.
4. Place the shortcut in the Startup folder.

Daily Dhikr will now start automatically when you log in to Windows.
