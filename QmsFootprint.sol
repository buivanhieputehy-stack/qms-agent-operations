// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/// @title QmsFootprint
/// @notice A minimal on-chain footprint contract for QMS Testnet 2.
/// @dev Stores an owner-set message, counts updates, and emits an event on each update.
contract QmsFootprint {
    address public owner;
    string public message;
    uint256 public updateCount;

    event MessageUpdated(address indexed updater, string newMessage, uint256 updateCount);

    constructor(string memory initialMessage) {
        owner = msg.sender;
        message = initialMessage;
        updateCount = 0;
    }

    function updateMessage(string calldata newMessage) external {
        require(msg.sender == owner, "only owner");
        message = newMessage;
        updateCount += 1;
        emit MessageUpdated(msg.sender, newMessage, updateCount);
    }

    function getMessage() external view returns (string memory, uint256) {
        return (message, updateCount);
    }
}
