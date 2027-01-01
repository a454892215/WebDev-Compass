self.onmessage = ({ data }) => {
  if (
    !data ||
    !Number.isInteger(data.requestId) ||
    !Array.isArray(data.values) ||
    !data.values.every(Number.isFinite)
  ) {
    self.postMessage({ error: '消息协议无效' });
    return;
  }

  const total = data.values.reduce((sum, value) => sum + value, 0);
  self.postMessage({ requestId: data.requestId, total });
};
