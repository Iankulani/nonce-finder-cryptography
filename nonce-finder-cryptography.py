"""
author ian carter kulani
version:0.0.1
"""

import hashlib
import time
import sys

class NonceFinder:
    def __init__(self, data_prefix="", required_zeros=5):
        """
        Initialize the nonce finder.
        
        Args:
            data_prefix (str): The base data to hash
            required_zeros (int): Number of leading zeros required
        """
        self.data_prefix = data_prefix
        self.required_zeros = required_zeros
        self.target_prefix = "0" * required_zeros
        
    def find_nonce(self, max_attempts=None, verbose=False):
        """
        Find a nonce that produces a hash with the required leading zeros.
        
        Args:
            max_attempts (int): Maximum number of attempts before giving up
            verbose (bool): Whether to show progress
            
        Returns:
            tuple: (nonce, hash_value, attempts, time_elapsed) or (None, None, attempts, time_elapsed) if not found
        """
        nonce = 0
        attempts = 0
        start_time = time.time()
        
        # Pre-calculate the encoded prefix for efficiency
        prefix_bytes = self.data_prefix.encode()
        
        while max_attempts is None or attempts < max_attempts:
            # Convert nonce to string and encode
            nonce_str = str(nonce)
            input_data = prefix_bytes + nonce_str.encode()
            
            # Calculate SHA256 hash
            hash_result = hashlib.sha256(input_data).hexdigest()
            attempts += 1
            
            # Check if hash starts with the required zeros
            if hash_result.startswith(self.target_prefix):
                elapsed_time = time.time() - start_time
                if verbose:
                    print(f"\nFound after {attempts:,} attempts ({elapsed_time:.2f} seconds)")
                    print(f"Hash rate: {attempts/elapsed_time:,.0f} hashes/sec")
                return nonce, hash_result, attempts, elapsed_time
            
            # Increment nonce
            nonce += 1
            
            # Show progress for long searches
            if verbose and attempts % 1000000 == 0:
                elapsed = time.time() - start_time
                if elapsed > 0:
                    rate = attempts / elapsed
                    print(f"Attempts: {attempts:,} | Rate: {rate:,.0f} hashes/sec", 
                          end='\r', file=sys.stderr)
        
        elapsed_time = time.time() - start_time
        if verbose:
            print(f"\nFailed to find nonce after {attempts:,} attempts")
        return None, None, attempts, elapsed_time

def main():
    """Example usage of the NonceFinder class."""
    # Example 1: Basic usage
    print("=== Example 1: Finding a nonce for 'Hello, World! ' ===")
    finder1 = NonceFinder(data_prefix="Hello, World! ", required_zeros=5)
    nonce1, hash1, attempts1, time1 = finder1.find_nonce(verbose=True)
    
    if nonce1 is not None:
        print(f"\nNonce found: {nonce1}")
        print(f"Input: '{finder1.data_prefix + str(nonce1)}'")
        print(f"SHA256: {hash1}")
        print(f"Time: {time1:.2f} seconds")
        print(f"Attempts: {attempts1:,}")
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: With different data
    print("=== Example 2: Finding a nonce for 'Blockchain ' ===")
    finder2 = NonceFinder(data_prefix="Blockchain ", required_zeros=5)
    nonce2, hash2, attempts2, time2 = finder2.find_nonce(verbose=True)
    
    if nonce2 is not None:
        print(f"\nNonce found: {nonce2}")
        print(f"Input: '{finder2.data_prefix + str(nonce2)}'")
        print(f"SHA256: {hash2}")
        print(f"Time: {time2:.2f} seconds")
        print(f"Attempts: {attempts2:,}")
    
    print("\n" + "="*50 + "\n")
    
    # Example 3: Finding a nonce with more zeros (more difficult)
    print("=== Example 3: Finding a nonce with 6 zeros (more difficult) ===")
    finder3 = NonceFinder(data_prefix="Bitcoin ", required_zeros=6)
    nonce3, hash3, attempts3, time3 = finder3.find_nonce(max_attempts=10000000, verbose=True)
    
    if nonce3 is not None:
        print(f"\nNonce found: {nonce3}")
        print(f"Input: '{finder3.data_prefix + str(nonce3)}'")
        print(f"SHA256: {hash3}")
        print(f"Time: {time3:.2f} seconds")
        print(f"Attempts: {attempts3:,}")
    else:
        print(f"\nNo nonce found within {attempts3:,} attempts")

if __name__ == "__main__":
    main()