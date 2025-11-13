class SequenceGenerator {
  constructor() {
    this.counter = 1;
  }

  getNextId() {
    const nextId = `NZ-${this.counter.toString().padStart(4, '0')}`;
    this.counter++;
    return nextId;
  }
}

module.exports = { SequenceGenerator };