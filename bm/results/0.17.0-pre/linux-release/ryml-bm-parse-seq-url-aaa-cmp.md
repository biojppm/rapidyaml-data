## parse benchmark: seq-url-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-url-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-url-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-url-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-url-aaa-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-url-aaa-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url-aaa: MB/s](./ryml-bm-parse-seq-url-aaa-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-url-aaa-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url-aaa: CPU time](./ryml-bm-parse-seq-url-aaa-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-url-aaa-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: seq-url-aaa                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  282.15 |  27.07x | 2607.41% |          2.76 |       0.04x |     -96.31% |
| ryml.ievt_noresize  |  291.31 |  27.95x | 2695.34% |          2.68 |       0.04x |     -96.42% |
| ryml.tree           |  275.26 |  26.41x | 2541.33% |          2.83 |       0.04x |     -96.21% |
| libyaml_arena       |   83.59 |   8.02x |  702.08% |          9.33 |       0.12x |     -87.53% |
| libyaml_arena_reuse |   86.46 |   8.30x |  729.65% |          9.02 |       0.12x |     -87.95% |
| libfyaml_arena      |   87.03 |   8.35x |  735.14% |          8.96 |       0.12x |     -88.03% |
| yamlcpp_arena       |   10.42 |   1.00x |    0.00% |         74.85 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

