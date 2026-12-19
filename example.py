from phoenix import Trade, simulate

if __name__ == "__main__":
    print(simulate([Trade(100, 105), Trade(100, 98), Trade(100, 95, -1)]))
