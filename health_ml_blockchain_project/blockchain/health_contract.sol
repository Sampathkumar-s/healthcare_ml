// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract HealthData {

    struct Record {
        string day;
        uint heartRate;
        uint temperature;
        uint spo2;
    }

    Record[] public records;

    function storeData(
        string memory _day,
        uint _hr,
        uint _temp,
        uint _spo2
    ) public {
        records.push(Record(_day, _hr, _temp, _spo2));
    }

    function getRecord(uint index) public view returns (
        string memory, uint, uint, uint
    ) {
        Record memory r = records[index];
        return (r.day, r.heartRate, r.temperature, r.spo2);
    }
}
