class GoogleSheetsManager {
  async addAttraction(data) {
    // 这里先模拟成功，稍后配置实际的Google Sheets集成
    console.log('模拟保存到Google Sheets:', data);
    return { success: true };
  }
}

module.exports = { GoogleSheetsManager };