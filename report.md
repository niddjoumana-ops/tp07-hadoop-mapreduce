# TP07 Report - Hadoop MapReduce

**Environment:** Ubuntu 26.04 (WSL2), Hadoop 3.3.6 pseudo-distributed, OpenJDK 11, Python 3.14

## Results table

| Experiment | Input | Mappers | Reducers | Time | Observations |
|---|---|---|---|---|---|
| WordCount | 185 B | 2 | 1 | 19 s | 21 distinct words, in=2 |
| Dept counts | 1002 B | 2 | 1 | see screenshot 03 | 3/3/3 |
| Event types | 1002 B | 2 | 1 | 20 s | 9/2/1 |
| Reducers=2 | 1002 B | 2 | 2 | see screenshot 05 | 2 part files, same totals |
| Combiner | 1002 B | 2 | 1 | see screenshot 06 | Map output 9, Combine input 9, Combine output 6, Reduce input 6 |
| Map-only | 1002 B | 2 | 0 | see screenshot 07 | 2 unsorted part files, 4 records |
| Large (20,000 rows) | 1.01 MB | 2 | 1 | see screenshot 08 | Map input 20001, Map output 11850, Reduce input 11850 |

Note: timings come from a single run on a small pseudo-distributed setup and are dominated by JVM and task startup, so no performance conclusion is drawn.

## Corrections to the lab text
- Mathematics has 3 check-ins (ids 2, 6, 12), not 2. Total check-ins = 9, which matches Objective B.
- The word "in" appears twice in wordcount.txt, not once.

## Answers
1. **HDFS** stores data, **YARN** schedules resources, **MapReduce** executes the computation.
2. HDFS file -> input splits -> mappers -> partitioner -> shuffle and sort -> reducers -> part files in HDFS.
3. The Streaming mapper receives text lines on stdin (the byte-offset key is not visible). WordCount emits (word, 1).
4. Shuffle and Sort transfers map output to reducers and groups and sorts it by key. All values of a key must reach the same reducer, otherwise the totals would be partial and wrong.
5. The partitioner decides which reducer gets each key. If a key is sent to several reducers, its aggregate is split across output files and the result is wrong.
6. A combiner aggregates locally on each mapper, so fewer records cross the network (9 -> 6 in my run). It is safe when the operation is associative and commutative (sum, max); averages need (sum, count).
7. Hadoop refuses an existing output directory to avoid overwriting previous results.
8. The number of splits determines the number of mappers. It is not always one mapper per file: large files are split, and even my tiny files produced 2 mappers.
9. Spark Streaming: continuous, Kafka input, low latency, state with checkpoints. MapReduce: batch, HDFS input, higher latency, recovery by re-running tasks.
10. (a) Continuous campus alerts: Spark Structured Streaming (low latency). (b) Nightly analysis of huge historical data: MapReduce (or Spark batch), because it is throughput-oriented and fault tolerant.
11. One reducer gives 1 sorted part file. Two reducers give 2 part files with the same totals (the partitioner split the keys: Computer Science and Physics in part-00000, Mathematics in part-00001). Map-only gives no shuffle or sort, so output is unsorted, one file per mapper.
12. **Problems encountered:**
    - nano did not save my edit. Evidence: `cat` showed the old file. Fix: rewrote the file with `cat > file << 'EOF'`.
    - `Connection refused` on HDFS after closing Ubuntu. Evidence: the error message. Fix: `start-dfs.sh` and `start-yarn.sh`.
    - `yarn application -list` was empty after restart. Fix: ran a new job so it appeared.

## Screenshots
See the `screenshots/` folder (01 to 10).
