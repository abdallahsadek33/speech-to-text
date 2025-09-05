mediaRecorder.onstop = async () => {
  clearInterval(interval);
  const audioBlob = new Blob(audioChunks);
  const formData = new FormData();
  formData.append('audio_data', audioBlob, 'audio.wav');

  console.log("Sending audio data to server..."); // رسالة تصحيحية
  const response = await fetch('/convert', {
      method: 'POST',
      body: formData,
  });

  console.log("Received response from server..."); // رسالة تصحيحية
  const result = await response.json();

  if (response.ok) {
      outputDiv.textContent = `النص المحول: ${result.text}`;
      console.log(result.text); // عرض النص المحول في وحدة التحكم
  } else {
      outputDiv.textContent = result.error;
      console.error(result.error); // عرض الخطأ في وحدة التحكم
  }

  waveContainer.removeChild(waveDiv);
};
