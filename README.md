# Nemo GStreamer Filter (ROS 2 Humble)

A ROS 2 package designed for low-latency H.264 video streaming and real-time computer vision in challenging lighting conditions. This package provides a UDP video stream transmitter and a receiver node featuring an integrated **Software Image Signal Processor (ISP)** via OpenCV.

It is specifically designed to recover washed-out camera feeds caused by intense outdoor sunlight, allowing autonomous pipeline and docking marker detection algorithms to function reliably.

### Features
* **Software Exposure Control:** Real-time UI sliders for Brightness, Contrast, and Gamma adjustments.
* **Quick-Toggle Lighting Modes:** Pre-tuned modes (Evening/Normal, Afternoon Bright, Custom) to instantly adapt to shifting sun glare.
* **Integrated Vision Pipeline:** Built-in ArUco marker detection (Dictionaries 4x4 to 7x7) and color-masking for pipeline tracking.
* **Low-Latency Transport:** Hardware-agnostic GStreamer H.264 encoding over UDP.

---

## System Architecture

### Transmitter (TX)
`transmitter` — Captures video from a V4L2 device, encodes it to H.264, and sends RTP packets over UDP.

**Default Pipeline:**
`v4l2src device=/dev/video0 ! video/x-raw,width=640,height=480,framerate=30/1 ! videoconvert ! x264enc tune=zerolatency speed-preset=veryfast bitrate=5000 key-int-max=60 bframes=0 ! rtph264pay config-interval=1 pt=96 ! udpsink host=192.168.2.1 port=5000`

### Receiver (RX)
`receiver` — Receives RTP H.264 over UDP, decodes it into an OpenCV `appsink`, applies the Software ISP filters, and runs the AUV detection logic.

**Default Pipeline:**
`udpsrc port=5000 caps="application/x-rtp, media=video, encoding-name=H264, payload=96" ! rtpjitterbuffer latency=10 ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! video/x-raw, format=BGR ! appsink drop=True max-buffers=1 sync=false`

---

## Requirements

### System Dependencies (Ubuntu 22.04)
Ensure you have the necessary GStreamer plugins and Python bindings installed:

```bash
sudo apt update
sudo apt install -y \
  gstreamer1.0-tools \
  gstreamer1.0-plugins-base \
  gstreamer1.0-plugins-good \
  gstreamer1.0-plugins-bad \
  gstreamer1.0-plugins-ugly \
  gstreamer1.0-libav \
  python3-gi \
  gir1.2-gstreamer-1.0 \
  gir1.2-gobject-2.0 \
  v4l-utils
```

## Build Instructions

Navigate to the root of your ROS 2 workspace, build the package, and source the overlay:

```bash
cd ~/ros2_ws
colcon build --packages-select nemo_gstream_filter
source install/setup.bash
```

---

## Running the System

**Step 1 — Start the Transmitter (On the AUV / Camera Device)**
Make sure to configure the `host` parameter to point to the IP address of your receiving machine if you aren't running this locally.

```bash
ros2 run nemo_gstream_filter transmitter
```

**Step 2 — Start the Receiver (On the Host Machine)**
This will launch the UDP listener, the vision feed window, and the interactive Filter Controls UI.

```bash
ros2 run nemo_gstream_filter receiver
```

 **Usage Note:** Use the Filter Controls window to switch modes. Select Mode 1 for immediate glare reduction during bright afternoon tests, or Mode 2 to manually tune the Brightness, Contrast, and Gamma sliders.
