## parse benchmark: dq-crlf-pure

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-crlf-pure-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-crlf-pure-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-crlf-pure

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-crlf-pure-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-crlf-pure-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-pure: MB/s](./ryml-bm-parse-dq-crlf-pure-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-crlf-pure-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-pure: CPU time](./ryml-bm-parse-dq-crlf-pure-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-crlf-pure-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: dq-crlf-pure                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  200.91 |   7.80x |  680.05% |          6.14 |       0.13x |     -87.18% |
| ryml.ievt_noresize  |  206.82 |   8.03x |  703.02% |          5.97 |       0.12x |     -87.55% |
| ryml.tree           |  219.94 |   8.54x |  753.96% |          5.61 |       0.12x |     -88.29% |
| libyaml_arena       |  184.99 |   7.18x |  618.24% |          6.67 |       0.14x |     -86.08% |
| libyaml_arena_reuse |  182.45 |   7.08x |  608.39% |          6.76 |       0.14x |     -85.88% |
| libfyaml_arena      |   69.48 |   2.70x |  169.78% |         17.76 |       0.37x |     -62.93% |
| yamlcpp_arena       |   25.76 |   1.00x |    0.00% |         47.92 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

