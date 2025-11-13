const { GoogleSheetsManager } = require('./google-sheets');
const { SequenceGenerator } = require('./sequence-generator');

module.exports = async (req, res) => {
  if (req.method === 'POST') {
    try {
      const tallyData = req.body;
      console.log('收到Tally数据:', tallyData);
      
      // 生成序号
      const sequenceGenerator = new SequenceGenerator();
      const nextId = sequenceGenerator.getNextId();
      
      // 准备数据
      const attractionData = {
        id: nextId,
        chinese_name: tallyData.chinese_name,
        english_name: tallyData.english_name,
        region: tallyData.region,
        attraction_type: tallyData.attraction_type
      };
      
      // 保存到Google Sheets
      const sheetsManager = new GoogleSheetsManager();
      await sheetsManager.addAttraction(attractionData);
      
      res.status(200).json({ 
        status: 'success', 
        id: nextId,
        message: '数据接收成功'
      });
    } catch (error) {
      console.error('处理Webhook时出错:', error);
      res.status(500).json({ 
        status: 'error', 
        message: error.message 
      });
    }
  } else {
    res.status(200).json({ status: 'healthy' });
  }
};