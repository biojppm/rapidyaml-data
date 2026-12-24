## parse benchmark: seq-e1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-e1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-e1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-e1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-e1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-e1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-e1k: MB/s](./ryml-bm-parse-seq-e1k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-e1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-e1k: CPU time](./ryml-bm-parse-seq-e1k-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-e1k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: seq-e1k                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  489.83 |  33.39x | 3239.31% |          1.68 |       0.03x |     -97.01% |
| ryml.ievt_noresize  |  477.50 |  32.55x | 3155.23% |          1.72 |       0.03x |     -96.93% |
| ryml.tree           |  488.01 |  33.27x | 3226.90% |          1.68 |       0.03x |     -96.99% |
| libyaml_arena       |  102.28 |   6.97x |  597.30% |          8.03 |       0.14x |     -85.66% |
| libyaml_arena_reuse |  100.95 |   6.88x |  588.18% |          8.14 |       0.15x |     -85.47% |
| libfyaml_arena      |  200.61 |  13.68x | 1267.58% |          4.10 |       0.07x |     -92.69% |
| yamlcpp_arena       |   14.67 |   1.00x |    0.00% |         56.01 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

