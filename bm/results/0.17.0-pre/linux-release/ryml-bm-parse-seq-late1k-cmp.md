## parse benchmark: seq-late1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-late1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-late1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-late1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-late1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-late1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-late1k: MB/s](./ryml-bm-parse-seq-late1k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-late1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-late1k: CPU time](./ryml-bm-parse-seq-late1k-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-late1k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: seq-late1k                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  497.90 |  33.84x | 3284.36% |          1.65 |       0.03x |     -97.05% |
| ryml.ievt_noresize  |  499.11 |  33.93x | 3292.62% |          1.65 |       0.03x |     -97.05% |
| ryml.tree           |  492.37 |  33.47x | 3246.76% |          1.67 |       0.03x |     -97.01% |
| libyaml_arena       |  102.00 |   6.93x |  593.33% |          8.05 |       0.14x |     -85.58% |
| libyaml_arena_reuse |  101.55 |   6.90x |  590.28% |          8.09 |       0.14x |     -85.51% |
| libfyaml_arena      |  201.54 |  13.70x | 1269.93% |          4.08 |       0.07x |     -92.70% |
| yamlcpp_arena       |   14.71 |   1.00x |    0.00% |         55.85 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

