## parse benchmark: seq-hash-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-hash-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-hash-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-hash-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-hash-aaa-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-hash-aaa-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash-aaa: MB/s](./ryml-bm-parse-seq-hash-aaa-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-hash-aaa-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash-aaa: CPU time](./ryml-bm-parse-seq-hash-aaa-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-hash-aaa-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: seq-hash-aaa                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  321.05 |  29.09x | 2809.22% |          3.43 |       0.03x |     -96.56% |
| ryml.ievt_noresize  |  332.25 |  30.11x | 2910.72% |          3.31 |       0.03x |     -96.68% |
| ryml.tree           |  311.92 |  28.27x | 2726.52% |          3.53 |       0.04x |     -96.46% |
| libyaml_arena       |   97.35 |   8.82x |  782.19% |         11.30 |       0.11x |     -88.66% |
| libyaml_arena_reuse |   99.89 |   9.05x |  805.19% |         11.01 |       0.11x |     -88.95% |
| libfyaml_arena      |   98.31 |   8.91x |  790.84% |         11.19 |       0.11x |     -88.77% |
| yamlcpp_arena       |   11.04 |   1.00x |    0.00% |         99.68 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

